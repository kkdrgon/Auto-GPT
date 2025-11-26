import type { FC } from "react";

type MenuKey = "dashboard" | "workflow";

type SidebarProps = {
  active: MenuKey;
  onSelect: (key: MenuKey) => void;
};

const items: { key: MenuKey; label: string; description: string }[] = [
  { key: "dashboard", label: "仪表盘", description: "组织 & KPI" },
  { key: "workflow", label: "流程编排", description: "YAML 模板" },
];

const Sidebar: FC<SidebarProps> = ({ active, onSelect }) => (
  <aside className="sidebar">
    <div className="logo">Nova ERP</div>
    <nav>
      {items.map((item) => (
        <button
          key={item.key}
          className={`nav-item ${active === item.key ? "active" : ""}`}
          onClick={() => onSelect(item.key)}
          type="button"
        >
          <span className="nav-title">{item.label}</span>
          <span className="nav-desc">{item.description}</span>
        </button>
      ))}
    </nav>
  </aside>
);

export default Sidebar;
