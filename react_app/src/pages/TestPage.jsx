import { useNavigate } from 'react-router-dom'
import '../styles/TestPage.css'

export function TestPage() {
  const navigate = useNavigate()

  return (
    <div className="test-page">
      <div className="test-container">
        <div className="test-header">
          <h1>🧪 Test Page</h1>
          <p>This is the test page component</p>
        </div>

        <div className="test-content">
          <div className="test-card">
            <h2>Welcome to Test Page</h2>
            <p>You've successfully navigated using React Router!</p>
            <p>This demonstrates client-side routing in your React portal.</p>
          </div>

          <div className="test-features">
            <h3>Features:</h3>
            <ul>
              <li>✨ React Router DOM integration</li>
              <li>📱 Custom page component</li>
              <li>🔙 Back navigation</li>
              <li>🎯 Route-based page management</li>
            </ul>
          </div>
        </div>

        <button onClick={() => navigate('/')} className="back-button">
          ← Back to Tasks
        </button>
      </div>
    </div>
  )
}

export default TestPage
