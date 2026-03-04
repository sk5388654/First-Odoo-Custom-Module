// import { useState } from 'react'

// /**
//  * TaskItem Component
//  * Displays a single task with actions
//  */
// export function TaskItem({ task, onToggle, onDelete, onEdit }) {
//   const [isEditing, setIsEditing] = useState(false)
//   const [editedName, setEditedName] = useState(task.name)

//   const handleSaveEdit = () => {
//     if (editedName.trim() && onEdit) {
//       onEdit(task.id, editedName)
//       setIsEditing(false)
//     }
//   }

//   return (
//     <div className={`task-item ${task.is_done ? 'completed' : ''}`}>
//       <input
//         type="checkbox"
//         checked={task.is_done}
//         onChange={() => onToggle(task.id)}
//         className="task-checkbox"
//       />
      
//       {isEditing ? (
//         <input
//           type="text"
//           value={editedName}
//           onChange={(e) => setEditedName(e.target.value)}
//           onBlur={handleSaveEdit}
//           onKeyPress={(e) => e.key === 'Enter' && handleSaveEdit()}
//           autoFocus
//           className="task-edit-input"
//         />
//       ) : (
//         <div className="task-content">
//           <h3>{task.name}</h3>
//           {task.description && <p>{task.description}</p>}
//           <span className={`status-badge ${task.status}`}>{task.status}</span>
//         </div>
//       )}

//       <div className="task-actions">
//         {!isEditing && (
//           <>
//             <button onClick={() => setIsEditing(true)} title="Edit">✎</button>
//             {onDelete && <button onClick={() => onDelete(task.id)} title="Delete">🗑</button>}
//           </>
//         )}
//       </div>
//     </div>
//   )
// }

// export default TaskItem
