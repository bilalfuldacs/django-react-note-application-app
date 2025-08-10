import React, { useState, useEffect } from 'react'
import api from '../api'
import Notes from '../components/Notes'
import '../style/home.css'
import '../style/Form.css'
import '../style/loadingindicator.css'

const Home = () => {
    const[notes, setNotes] = useState([]);
    const[title, setTitle] = useState("");
    const[content, setContent] = useState("");
   
    const getNotes = async () => {
        const response = await api.get("/api/notes/").then((res) => {
            setNotes(res.data);
        }).catch((err) => {
            console.log(err);
        });
    }

    const deleteNote = async (id) => {
        const response = await api.delete(`/api/notes/${id}/`).then((res) => {
            getNotes();
        }).catch((err) => {
            console.log(err);
        });
    }

    const createNote = async () => {
        if (!title.trim() || !content.trim()) return;
        
        const response = await api.post("/api/notes/create/", {
            title,
            content
        }).then((res) => {
            getNotes();
            setTitle("");
            setContent("");
        }).catch((err) => { 
            console.log(err);
        });
    }

    useEffect(() => {
        getNotes();
    }, []);
  return (
    <div className="home-container">
      <h1 className="home-title">My Notes</h1>
      
      <div className="notes-grid">
        {notes.length > 0 ? (
          notes.map((note) => (
            <Notes key={note.id} notes={note} deleteNote={deleteNote} />
          ))
        ) : (
          <div className="empty-notes">
            <h3>No notes yet</h3>
            <p>Create your first note to get started!</p>
          </div>
        )}
      </div>

      <div className="create-note-section">
        <h2 className="create-note-title">Create New Note</h2>
        <div className="form-row">
          <input 
            type="text" 
            placeholder="Note title" 
            value={title} 
            onChange={(e) => setTitle(e.target.value)}
            className="form-input"
          />
          <input 
            type="text" 
            placeholder="Note content" 
            value={content} 
            onChange={(e) => setContent(e.target.value)}
            className="form-input"
          />
        </div>
        <button 
          onClick={createNote} 
          className="create-button"
          disabled={!title.trim() || !content.trim()}
        >
          Create Note
        </button>
      </div>
    </div>
  )
}

export default Home 