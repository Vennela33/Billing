import { Navigate } from "react-router-dom";

function CustomerRoute({ children }) {
  const role = localStorage.getItem("role");

  if (role !== "customer") {
    return <Navigate to="/" />;
  }

  return children;
}

export default CustomerRoute;