import React, { useEffect, useState } from "react";
import API from "../services/api";
import { useParams } from "react-router-dom";

function InvoiceDetails() {
  const { id } = useParams();
  const [inv, setInv] = useState(null);

  useEffect(() => {
    API.get(`/invoices/${id}`).then(res => setInv(res.data));
  }, [id]);
  if (!inv) return <p>Loading...</p>;

  return (
    <div>
      <h2>Invoice Details</h2>

      <p>Total: {inv.total_amount}</p>
      <p>Status: {inv.status}</p>

      {inv.items && inv.items.length > 0 ? (
  inv.items.map((item, i) => (
    <div key={i}>
      <p>Product: {item.product_name || item.product}</p>
      <p>Qty: {item.quantity || item.qty}</p>
      <p>Price: {item.price}</p>
    </div>
  ))
) : (
  <p>No items found</p>
)}
      <a href={`/pay/${inv.id}`}>Pay</a>
    </div>
  );
}

export default InvoiceDetails;