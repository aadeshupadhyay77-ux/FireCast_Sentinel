import { Navigate, Route, Routes } from "react-router-dom";
import "./App.css";

import MainLayout from "./components/layout/MainLayout";
import ProtectedRoute from "./components/auth/ProtectedRoute";

import Login from "./pages/Login";
import Register from "./pages/Register";
import Overview from "./pages/Overview";
import FireRiskMap from "./pages/FireRiskMap";
import WeatherPage from "./pages/WeatherPage";
import GridDetails from "./pages/GridDetails";
import ModelInsights from "./pages/ModelInsights";
import LivePrediction from "./pages/LivePrediction";

function App() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />

      <Route element={<ProtectedRoute />}>
        <Route element={<MainLayout />}>
          <Route path="/" element={<Overview />} />
          <Route path="/fire-map" element={<FireRiskMap />} />
          <Route path="/prediction" element={<LivePrediction />} />
          <Route path="/weather" element={<WeatherPage />} />
          <Route path="/grids" element={<GridDetails />} />
          <Route path="/model-insights" element={<ModelInsights />} />
        </Route>
      </Route>

      <Route path="*" element={<Navigate to="/" replace />} />
    </Routes>
  );
}

export default App;
