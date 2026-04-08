import React, { useEffect, useState } from "react";
import API from "../services/api";

function Invoices() {
  const [data, setData] = useState([]);

  useEffect(() => {
    API.get("/invoices").then(res => {
      setData(res.data.data || res.data);
    });
  }, []);

  return (
    <div>
      <h2>Invoices</h2>

      {data.map(inv => (
        <div key={inv.id} className="card">
          <p>ID: {inv.id}</p>
          <p>Amount: {inv.total_amount}</p>
          <p>Status: {inv.status}</p>

          <a href={`/invoice/${inv.id}`}>View</a>
        </div>
      ))}
    </div>
  );
}

export default Invoices;