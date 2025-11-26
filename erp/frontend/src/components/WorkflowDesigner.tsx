import { useEffect, useState } from "react";
import { getWorkflowTemplate, getWorkflowTemplates } from "../lib/api";

type WorkflowDefinition = {
  meta: {
    name: string;
    version: string;
    description?: string;
  };
  states: Record<string, { label: string; owner?: string }>;
  transitions: { name: string; from: string; to: string; condition?: string }[];
};

const WorkflowDesigner = () => {
  const [templates, setTemplates] = useState<string[]>([]);
  const [selected, setSelected] = useState<string>("");
  const [definition, setDefinition] = useState<WorkflowDefinition | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    getWorkflowTemplates().then(setTemplates).catch((err) => setError(err.message));
  }, []);

  useEffect(() => {
    if (!selected) return;
    getWorkflowTemplate(selected)
      .then((data) => {
        setDefinition(data);
        setError(null);
      })
      .catch((err) => setError(err.message));
  }, [selected]);

  return (
    <section className="card">
      <h2>流程模板</h2>
      <p>选择 YAML 模板以预览状态与流转条件。</p>
      <div className="designer-grid">
        <div>
          <label htmlFor="workflow-select">模板</label>
          <select
            id="workflow-select"
            value={selected}
            onChange={(event) => setSelected(event.target.value)}
          >
            <option value="">请选择</option>
            {templates.map((tpl) => (
              <option key={tpl} value={tpl}>
                {tpl}
              </option>
            ))}
          </select>
        </div>
        {error && <div className="error">{error}</div>}
        {definition && (
          <div className="workflow-preview">
            <h3>
              {definition.meta.name} · {definition.meta.version}
            </h3>
            <p>{definition.meta.description}</p>
            <div className="states">
              {Object.entries(definition.states).map(([key, value]) => (
                <div key={key} className="state-chip">
                  <strong>{value.label}</strong>
                  <span>{value.owner}</span>
                </div>
              ))}
            </div>
            <table>
              <thead>
                <tr>
                  <th>步骤</th>
                  <th>从</th>
                  <th>到</th>
                  <th>条件</th>
                </tr>
              </thead>
              <tbody>
                {definition.transitions.map((transition) => (
                  <tr key={transition.name}>
                    <td>{transition.name}</td>
                    <td>{transition.from}</td>
                    <td>{transition.to}</td>
                    <td>{transition.condition || "-"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </section>
  );
};

export default WorkflowDesigner;
