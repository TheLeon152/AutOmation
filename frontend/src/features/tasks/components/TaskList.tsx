import "./tasks.css";

import type { Task } from "../../../shared/types/task";
import { TaskItem } from "./TaskItem";

type Props = {
  tasks: Task[];
};

export function TaskList({ tasks }: Props) {
  return (
    <ul className="taskList">
      {tasks.map((task) => (
        <TaskItem key={task.id} task={task} />
      ))}
    </ul>
  );
}