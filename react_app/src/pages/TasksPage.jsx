import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import axios from 'axios'
import '../App.css'

function TasksPage() {
  const navigate = useNavigate()
  const [tasks, setTasks] = useState([])
  const [newTaskName, setNewTaskName] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const [creatingTask, setCreatingTask] = useState(false)

  useEffect(() => {
    fetchTasks()
  }, [])

  const fetchTasks = async () => {
    try {
      const response = await axios.get('/first_odoo_custom_module/tasks')
      setTasks(response.data.tasks)
      setError('')
    } catch (err) {
      console.error('Error fetching tasks:', err)
      setError('Failed to load tasks. Please refresh.')
    } finally {
      setLoading(false)
    }
  }

  const handleCreateTask = async (e) => {
    e.preventDefault()
    if (!newTaskName.trim()) return

    setCreatingTask(true)
    try {
      const response = await axios.post('/first_odoo_custom_module/tasks/create', {
        name: newTaskName,
        description: '',
      })
      setTasks([...tasks, response.data.task])
      setNewTaskName('')
      setError('')
    } catch (err) {
      console.error('Error creating task:', err)
      setError('Failed to create task. Please try again.')
    } finally {
      setCreatingTask(false)
    }
  }

  const handleToggleTask = async (taskId, currentState) => {
    try {
      await axios.post(`/first_odoo_custom_module/tasks/${taskId}/toggle`, {
        is_done: !currentState,
      })
      setTasks(tasks.map((task) => (task.id === taskId ? { ...task, is_done: !task.is_done } : task)))
    } catch (err) {
      console.error('Error updating task:', err)
      setError('Failed to update task. Please try again.')
    }
  }

  return (
    <div className="app-container">
      <h1>📋 My Tasks</h1>

      <div className="content-wrapper">
        {error && <div className="error-message">{error}</div>}

        <form onSubmit={handleCreateTask} className="task-form">
          <input
            type="text"
            value={newTaskName}
            onChange={(e) => setNewTaskName(e.target.value)}
            placeholder="Add a new task..."
            disabled={creatingTask}
          />
          <button type="submit" disabled={creatingTask || !newTaskName.trim()}>
            {creatingTask ? 'Creating...' : 'Add Task'}
          </button>
        </form>

        <button className="test-button" onClick={() => navigate('/test')}>
          🧪 Test
        </button>

        {loading ? (
          <div className="loading">Loading tasks...</div>
        ) : tasks.length === 0 ? (
          <div className="empty-state">No tasks yet. Create one to get started!</div>
        ) : (
          <div className="tasks-list">
            {tasks.map((task) => (
              <div key={task.id} className={`task-item ${task.is_done ? 'completed' : ''}`}>
                <input
                  type="checkbox"
                  checked={task.is_done}
                  onChange={() => handleToggleTask(task.id, task.is_done)}
                  className="task-checkbox"
                />
                <div className="task-content">
                  <h3>{task.name}</h3>
                  {task.description && <p>{task.description}</p>}
                  <span className={`status-badge ${task.status}`}>{task.status}</span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default TasksPage
