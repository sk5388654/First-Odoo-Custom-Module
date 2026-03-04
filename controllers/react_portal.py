import os
from odoo import http
from odoo.http import request
from werkzeug.utils import send_file
import json


class ReactPortalAPI(http.Controller):
    """
    API endpoints for the React portal integration
    Routes: /first_odoo_custom_module/tasks/*
    """

    @http.route(
        '/first_odoo_custom_module/tasks',
        type='http',
        auth='user',
        methods=['GET'],
        website=True,
        csrf=False
    )
    def get_tasks(self, **kwargs):
        """
        GET /first_odoo_custom_module/tasks
        Returns all tasks for the current user (or all if admin)
        """
        try:
            task_obj = request.env['todo.task'].sudo()
            tasks = task_obj.search([('active', '=', True)], order='create_date DESC')

            tasks_data = []
            for task in tasks:
                tasks_data.append({
                    'id': task.id,
                    'name': task.name,
                    'description': task.description or '',
                    'status': task.status,
                    'is_done': task.is_done,
                    'priority': task.priority,
                    'deadline': str(task.deadline) if task.deadline else None,
                    'sequence': task.sequence,
                })

            return request.make_response(
                json.dumps({'success': True, 'tasks': tasks_data}),
                headers=[('Content-Type', 'application/json')]
            )
        except Exception as e:
            return request.make_response(
                json.dumps({'success': False, 'error': str(e)}),
                headers=[('Content-Type', 'application/json'), ('Status', '500')]
            )

    @http.route(
        '/first_odoo_custom_module/tasks/create',
        type='http',
        auth='user',
        methods=['POST'],
        website=True,
        csrf=False
    )
    def create_task(self, **kwargs):
        """
        POST /first_odoo_custom_module/tasks/create
        Create a new task from the React portal
        
        Expected JSON body:
        {
            "name": "Task name",
            "description": "Optional description"
        }
        """
        try:
            data = json.loads(request.httprequest.data)
            
            # Validation
            if not data.get('name') or not data.get('name').strip():
                return request.make_response(
                    json.dumps({'success': False, 'error': 'Task name is required'}),
                    headers=[('Content-Type', 'application/json'), ('Status', '400')]
                )

            # Create task
            task_obj = request.env['todo.task'].sudo()
            new_task = task_obj.create({
                'name': data['name'].strip(),
                'description': data.get('description', '').strip(),
                'status': 'new',
                'is_done': False,
            })

            return request.make_response(
                json.dumps({
                    'success': True,
                    'message': 'Task created successfully',
                    'task': {
                        'id': new_task.id,
                        'name': new_task.name,
                        'description': new_task.description,
                        'status': new_task.status,
                        'is_done': new_task.is_done,
                    }
                }),
                headers=[('Content-Type', 'application/json')]
            )
        except json.JSONDecodeError:
            return request.make_response(
                json.dumps({'success': False, 'error': 'Invalid JSON'}),
                headers=[('Content-Type', 'application/json'), ('Status', '400')]
            )
        except Exception as e:
            return request.make_response(
                json.dumps({'success': False, 'error': str(e)}),
                headers=[('Content-Type', 'application/json'), ('Status', '500')]
            )

    @http.route(
        '/first_odoo_custom_module/tasks/<int:task_id>/toggle',
        type='http',
        auth='user',
        methods=['POST'],
        website=True,
        csrf=False
    )
    def toggle_task(self, task_id, **kwargs):
        """
        POST /first_odoo_custom_module/tasks/<task_id>/toggle
        Toggle the done status of a task
        
        Expected JSON body:
        {
            "is_done": true|false
        }
        """
        try:
            task = request.env['todo.task'].sudo().browse(task_id)
            
            if not task.exists():
                return request.make_response(
                    json.dumps({'success': False, 'error': 'Task not found'}),
                    headers=[('Content-Type', 'application/json'), ('Status', '404')]
                )

            data = json.loads(request.httprequest.data)
            is_done = data.get('is_done', not task.is_done)

            task.write({'is_done': is_done})

            return request.make_response(
                json.dumps({
                    'success': True,
                    'message': f'Task {"completed" if is_done else "reopened"} successfully',
                    'task': {
                        'id': task.id,
                        'name': task.name,
                        'is_done': task.is_done,
                        'status': task.status,
                    }
                }),
                headers=[('Content-Type', 'application/json')]
            )
        except json.JSONDecodeError:
            return request.make_response(
                json.dumps({'success': False, 'error': 'Invalid JSON'}),
                headers=[('Content-Type', 'application/json'), ('Status', '400')]
            )
        except Exception as e:
            return request.make_response(
                json.dumps({'success': False, 'error': str(e)}),
                headers=[('Content-Type', 'application/json'), ('Status', '500')]
            )

    @http.route(
        '/first_odoo_custom_module/react_portal',
        type='http',
        auth='user',
        methods=['GET'],
        website=True
    )
    def react_portal(self, **kwargs):
        """
        GET /first_odoo_custom_module/react_portal
        Legacy endpoint; kept for backwards compatibility.
        It simply redirects to the new production portal.
        """
        return http.redirect('/first_odoo_custom_module/portal')

    # ------------------------------------------------------------------
    # production build serving
    # ------------------------------------------------------------------

    @http.route(
        '/first_odoo_custom_module/portal',
        type='http',
        auth='public',
        website=True
    )
    def portal(self, **kwargs):
        """
        Serve the built React application from Odoo static files.
        """
        # compute module path relative to this file – build output lives in module/static/dist
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'static', 'dist'))
        index_path = os.path.join(base, 'index.html')
        try:
            with open(index_path, 'rb') as f:
                return request.make_response(f.read(), headers=[('Content-Type', 'text/html')])
        except IOError:
            return request.make_response(
                "<h1>Build not found</h1><p>Please run `npm run build` in the react_app folder.</p>",
                headers=[('Content-Type', 'text/html')],
                status=404,
            )

    @http.route(
        '/first_odoo_custom_module/static/<path:filename>',
        type='http',
        auth='public',
        website=True
    )
    def portal_static(self, filename, **kwargs):
        """
        Serve static assets (JS/CSS/images) from the built React bundle.
        Uses make_response instead of werkzeug.send_file to avoid environ requirement.
        """
        base = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'static', 'dist'))
        full_path = os.path.join(base, filename)
        if not os.path.isfile(full_path):
            return request.make_response('Not found', status=404)

        with open(full_path, 'rb') as f:
            data = f.read()

        # determine a simple content type
        if filename.endswith('.css'):
            ctype = 'text/css'
        elif filename.endswith('.js'):
            ctype = 'application/javascript'
        elif filename.endswith('.html'):
            ctype = 'text/html'
        elif filename.endswith('.json'):
            ctype = 'application/json'
        elif filename.endswith('.png'):
            ctype = 'image/png'
        elif filename.endswith('.jpg') or filename.endswith('.jpeg'):
            ctype = 'image/jpeg'
        else:
            ctype = 'application/octet-stream'

        return request.make_response(data, headers=[('Content-Type', ctype)])
