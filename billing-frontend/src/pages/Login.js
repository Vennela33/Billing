import React, { useState } from "react";
import API from "../services/api";
import { useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const navigate=useNavigate();

  const handleLogin = async () => {
    try {
      const res = await API.post("/login", {
        email,
        password,
      });

      const token=res.data.access_token;
      const role=res.data.role;

      localStorage.setItem("token", res.data.access_token);
      localStorage.setItem("role",res.data.role)
      alert("Login Success");
      if (role === "admin") {
        navigate("/admindashboard");
      } else if (role === "customer") {
        navigate("/dashboard");
      } else {
        alert("Unknown role");
      }
    } catch {
      alert("Invalid Login");
    }
  };


  return (
    <div className="container">
      <h2>Login</h2>

      <input placeholder="Email" onChange={e => setEmail(e.target.value)} />
      <input type="password" placeholder="Password"
        onChange={e => setPassword(e.target.value)} />

      <button onClick={handleLogin}>Login</button>
      <p>
      Don't have account? <a href="/register">Register</a>
      </p>
    </div>
  );
}


export default Login;