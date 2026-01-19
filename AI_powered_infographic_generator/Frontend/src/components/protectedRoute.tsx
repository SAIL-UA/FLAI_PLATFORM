import { Navigate } from "react-router-dom";

const protectedRoute = ({ children }: { children: JSX.Element }) => {
  const token = localStorage.getItem("token");

  return token ? children : <Navigate to="/login" replace />;
};

export default protectedRoute;
