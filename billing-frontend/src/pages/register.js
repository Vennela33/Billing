import React, { useState } from "react";
import API from "../services/api";

function Register() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("customer");

  const handleRegister = async () => {
    try {
      const res = await API.post("/register", {
        email,
        password,
        role,
      });

      alert("Registered Successfully");
      window.location.href = "/";

    } catch (err) {
      console.log(err.response?.data);
      alert("Registration Failed");
    }
  };

  return (
    <div className="container">
      <h2>Register</h2>

      <input
        placeholder="Email"
        onChange={(e) => setEmail(e.target.value)}
      />

      <input
        type="password"
        placeholder="Password"
        onChange={(e) => setPassword(e.target.value)}
      />

      <select onChange={(e) => setRole(e.target.value)}>
        <option value="customer">Customer</option>
        <option value="admin">Admin</option>
      </select>

      <button onClick={handleRegister}>Register</button>

      <p>
        Already have account? <a href="/">Login</a>
      </p>
    </div>
  );
}

export default Register;