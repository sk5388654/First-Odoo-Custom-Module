import TasksPage from '../pages/TasksPage'
import TestPage from '../pages/TestPage'

export const routes = [
  {
    path: '/',
    element: <TasksPage />,
    name: 'Tasks'
  },
  {
    path: '/test',
    element: <TestPage />,
    name: 'Test'
  }
]
