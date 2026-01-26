import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "../pages/Dashboard/Dashboard";
import Asset from "../pages/Asset/Asset";

const AppRouter = () => {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/asset/:ticker" element={<Asset />} />
      </Routes>
    </BrowserRouter>
  );
};

export default AppRouter;
