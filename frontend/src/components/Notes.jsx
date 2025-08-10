import React from 'react'
import '../style/notes.css'

const Notes = ({ notes, deleteNote }) => {
    const formatedDate = new Date(notes.created_at).toLocaleDateString('en-US', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    })
  return (
    <div key={notes.id} className='note-container'>
        <h3 className='note-title'>{notes.title}</h3>
        <p className='note-content'>{notes.content}</p>
        <p className='note-date'>{formatedDate}</p>
        <button className='note-delete' onClick={() => deleteNote(notes.id)}>Delete</button>
    </div>
  )
}

export default Notes