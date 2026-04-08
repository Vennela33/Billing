import React, { useState } from "react";
import API from "../services/api";

function CreateInvoice() {
  const [customerId, setCustomerId] = useState("");
  const [dueDate, setDueDate] = useState("");

  const [tax, setTax] = useState(0);
  const [discount, setDiscount] = useState(0);

  const [items, setItems] = useState([
    { product_name: "", quantity: 1, price: 0 }
  ]);

  // ➕ Add item
  const addItem = () => {
    setItems([...items, { product_name: "", quantity: 1, price: 0 }]);
  };

  // ✏ Update item
  const handleItemChange = (index, field, value) => {
    const updated = [...items];
    updated[index][field] =
      field === "product_name" ? value : Number(value);

    setItems(updated);
  };

  // 💰 Calculate total (frontend preview only)
  const calculateTotal = () => {
    const itemTotal = items.reduce(
      (sum, item) => sum + item.quantity * item.price,
      0
    );

    return itemTotal + Number(tax) - Number(discount);
  };

  // 🚀 Submit invoice
  const createInvoice = async () => {
    try {
      if (!customerId) {
        alert("Customer ID required");
        return;
      }

      const payload = {
        customer_id: Number(customerId),
        tax: Number(tax),
        discount: Number(discount),
        due_date: dueDate,
        items: items.map(item => ({
          product_name: item.product_name,
          quantity: Number(item.quantity),
          price: Number(item.price)
        }))
      };

      console.log("Sending payload:", payload);

      await API.post("/invoices", payload);

      alert("Invoice Created Successfully");

      // reset form
      setCustomerId("");
      setDueDate("");
      setTax(0);
      setDiscount(0);
      setItems([{ product_name: "", quantity: 1, price: 0 }]);

    } catch (err) {
      console.log(err.response?.data || err.message);
      alert(err.response?.data?.detail || "Error creating invoice");
    }
  };

  return (
    <div style={{ padding: "20px" }}>
      <h2>Create Invoice</h2>

      {/* CUSTOMER ID */}
      <input
        placeholder="Customer ID"
        value={customerId}
        onChange={(e) => setCustomerId(e.target.value)}
      />

      {/* DUE DATE */}
      <input
        type="date"
        value={dueDate}
        onChange={(e) => setDueDate(e.target.value)}
      />

      {/* ITEMS */}
      {items.map((item, index) => (
        <div key={index} style={{ marginBottom: "10px" }}>
          <input
            placeholder="Product Name"
            value={item.product_name}
            onChange={(e) =>
              handleItemChange(index, "product_name", e.target.value)
            }
          />

          <input
            type="number"
            placeholder="Qty"
            value={item.quantity}
            onChange={(e) =>
              handleItemChange(index, "quantity", e.target.value)
            }
          />

          <input
            type="number"
            placeholder="Price"
            value={item.price}
            onChange={(e) =>
              handleItemChange(index, "price", e.target.value)
            }
          />
        </div>
      ))}

      <button onClick={addItem}>+ Add Item</button>

      {/* TAX & DISCOUNT */}
      <input
        type="number"
        placeholder="Tax"
        value={tax}
        onChange={(e) => setTax(e.target.value)}
      />

      <input
        type="number"
        placeholder="Discount"
        value={discount}
        onChange={(e) => setDiscount(e.target.value)}
      />

      {/* TOTAL PREVIEW */}
      <h3>Total: ₹{calculateTotal()}</h3>

      <button onClick={createInvoice}>Create Invoice</button>
    </div>
  );
}

export default CreateInvoice;