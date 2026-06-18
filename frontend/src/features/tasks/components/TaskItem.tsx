import "./tasks.css";

import type { Task } from "../../../shared/types/task";

type Props = {
  task: Task;
};

export function TaskItem({ task }: Props) {
  return (
    <li className="taskItem">
      <div className="taskTitle">{task.title} (ID: {task.id})</div>

      <div className="taskMeta">
        {task.description && <span>{task.description}</span>}
      </div>
    </li>
  );
}