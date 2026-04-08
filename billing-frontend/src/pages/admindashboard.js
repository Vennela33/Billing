import React from "react";

function AdminDashboard() {
  return (
    <div>
      <h2>Admin Dashboard</h2>

      <div className="card">
        <a href="/create">➕ Create Invoice</a>
      </div>

      <div className="card">
        <a href="/invoices">📄 View Invoices</a>
      </div>
    </div>
  );
}

export default AdminDashboard;