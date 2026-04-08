import { BrowserRouter, Routes, Route } from "react-router-dom";
import Login from "./pages/Login";
import Dashboard from "./pages/dashboard";
import Invoices from "./pages/invoices";
import InvoiceDetails from "./pages/invoicedetails";
import Payment from "./pages/payment";
import CreateInvoice from "./pages/createinvoice";
import Register from "./pages/register";
import AdminDashboard from "./pages/admindashboard"
import logo from './logo.svg';
import CustomerRoute from "./pages/customerroute";
import './App.css';
import AdminRoute from "./pages/adminroute";

function App() {
  return (
    <div className="App">
      <header className="App-header">
        <BrowserRouter>
          <Routes>
            <Route path="/" element={<Login/>} />
            <Route path="/register" element={<Register/>}/>
            <Route path="/admindashboard" element={<AdminRoute><AdminDashboard/></AdminRoute>}/>
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/invoices" element={<Invoices />} />
            <Route path="/invoice/:id" element={<CustomerRoute><InvoiceDetails /></CustomerRoute>} />
            <Route path="/pay/:id" element={<CustomerRoute><Payment /></CustomerRoute>} />
            <Route path="/create" element={<AdminRoute><CreateInvoice /></AdminRoute>} />
        </Routes>
      </BrowserRouter>
      </header>
    </div>
  );
}

export default App;
