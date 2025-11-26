import { useEffect, useState } from "react";
import { getOrganizations, getWorkflows } from "../lib/api";

type Organization = {
  id: number;
  name: string;
  code: string;
  created_at: string;
};

type Workflow = {
  id: number;
  name: string;
  category: string;
  version: string;
};

const Dashboard = () => {
  const [organizations, setOrganizations] = useState<Organization[]>([]);
  const [workflows, setWorkflows] = useState<Workflow[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [orgs, flows] = await Promise.all([getOrganizations(), getWorkflows()]);
        setOrganizations(orgs);
        setWorkflows(flows);
      } catch (err) {
        setError(err instanceof Error ? err.message : "加载失败");
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) {
    return <div className="card">正在加载...</div>;
  }

  if (error) {
    return <div className="card error">{error}</div>;
  }

  return (
    <section className="grid">
      <div className="card">
        <h2>组织概览</h2>
        <p>共 {organizations.length} 个组织</p>
        <ul>
          {organizations.map((org) => (
            <li key={org.id}>
              <strong>{org.name}</strong> ({org.code})
            </li>
          ))}
        </ul>
      </div>
      <div className="card">
        <h2>流程定义</h2>
        <p>共 {workflows.length} 个已发布流程</p>
        <ul>
          {workflows.map((flow) => (
            <li key={flow.id}>
              {flow.name} · {flow.category} · {flow.version}
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
};

export default Dashboard;
