/**
 * ErrorAlert Component
 * Displays error messages with optional retry button
 */
export function ErrorAlert({ message, onRetry, onDismiss }) {
  return (
    <div className="error-alert">
      <div className="error-icon">⚠️</div>
      <div className="error-content">
        <p>{message}</p>
        <div className="error-actions">
          {onRetry && (
            <button onClick={onRetry} className="btn-retry">
              Retry
            </button>
          )}
          {onDismiss && (
            <button onClick={onDismiss} className="btn-dismiss">
              Dismiss
            </button>
          )}
        </div>
      </div>
    </div>
  )
}

export default ErrorAlert
