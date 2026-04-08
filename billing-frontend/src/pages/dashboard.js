import React, { useEffect, useState } from "react";
import API from "../services/api";

function Dashboard() {
  const [data, setData] = useState([]);

  useEffect(() => {
    API.get("/invoices").then(res => {
      setData(res.data.data || res.data);
    });
  }, []);

  const total = data.length;
  const paid = data.filter(i => i.status === "Paid").length;
  const pending = data.filter(i => i.status === "Pending").length;

  return (
    <div>
      <h2>Dashboard</h2>

      <div className="card">
        <p>Total: {total}</p>
        <p>Paid: {paid}</p>
        <p>Pending: {pending}</p>
      </div>
      <div className="card">
        <a href="/invoices">📄 View Invoices</a>
      </div>
    </div>
  );
}

export default Dashboard;