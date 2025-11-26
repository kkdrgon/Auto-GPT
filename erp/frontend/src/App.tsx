import { useState } from "react";
import Sidebar from "./components/Sidebar";
import Dashboard from "./pages/Dashboard";
import WorkflowDesigner from "./components/WorkflowDesigner";

const App = () => {
  const [activeView, setActiveView] = useState("dashboard");

  return (
    <div className="layout">
      <Sidebar active={activeView} onSelect={setActiveView} />
      <main className="content">
        {activeView === "dashboard" ? <Dashboard /> : <WorkflowDesigner />}
      </main>
    </div>
  );
};

export default App;
