import { NavLink } from "react-router-dom";
import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api";
import { ACCESS_TOKEN, REFRESH_TOKEN } from "../constant";
import { jwtDecode } from "jwt-decode";
import "../style/Form.css";

export const Form = ({ route,method}) => {
    const[username, setUsername] = useState("");
    const[isLoading, setIsLoading] = useState(false);
    const[password, setPassword] = useState("");
    const[email, setEmail] = useState("");
    const[confirmPassword, setConfirmPassword] = useState("");
    const[error, setError] = useState(null);
    const navigate = useNavigate();

    const name = method === "login" ? "Login" : "Register";

    const handleChange = (e,name) => {
        if(name=="username") setUsername(e.target.value);
        if(name=="password") setPassword(e.target.value);
    }

    const handleSubmit = async (e) => {
        e.preventDefault();
        setIsLoading(true);
        try {
            const response = await api.post(route, {
                username,
                password,
            });
            if(response.status === 200){
                localStorage.setItem(ACCESS_TOKEN, response.data.access);
                localStorage.setItem(REFRESH_TOKEN, response.data.refresh);
                // Navigate to home page after successful login
                setTimeout(() => navigate("/"), 100);
            }
            else{
                navigate("/login");
            }
        } catch(error){
            setError(error.response.data.detail);
        } finally{
            setIsLoading(false);
        }
    }


    return (    
        <form onSubmit={handleSubmit} className="form-container">
            <h1>{name}</h1>
            <input
                className="form-input"
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Username"
            />
            <input
                className="form-input"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Password"
            />
            {isLoading}
            <button className="form-button" type="submit">
                {name}
            </button>
        </form>
    )
}