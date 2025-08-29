import { useEffect, useRef } from "react";
import { Tooltip } from "bootstrap";
import { useExplorationProgress } from "./ExplorationProgress.jsx";

export default function ChartCard({
  title,
  description,
  info,
  header,
  footer,
  children,
}) {
  const infoRef = useRef(null);
  const { recordChart } = useExplorationProgress();

  useEffect(() => {
    if (infoRef.current) {
      const tooltip = new Tooltip(infoRef.current);
      return () => tooltip.dispose();
    }
  }, []);

  useEffect(() => {
    recordChart(title);
  }, [recordChart, title]);

  return (
    <div className="card h-100">
      {header && <div className="card-header">{header}</div>}
      <div className="card-body">
        <h5 className="card-title d-flex align-items-center">
          <span>{title}</span>
          {info && (
            <span
              ref={infoRef}
              className="ms-2 text-muted"
              data-bs-toggle="tooltip"
              data-bs-placement="right"
              title={info}
              style={{ cursor: "pointer" }}
            >
              ℹ️
            </span>
          )}
        </h5>
        {description && <p className="card-text">{description}</p>}
        {children}
      </div>
      {footer && <div className="card-footer">{footer}</div>}
    </div>
  );
}
