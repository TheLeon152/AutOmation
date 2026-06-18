import { getTasks } from "../../shared/api/taskApi";
import { useQuery } from "@tanstack/react-query";
import { TaskList } from "../../features/tasks/components/TaskList";
import { TaskCreateForm } from "../../features/tasks/components/TaskCreateForm";
import { TaskDeleteForm } from "../../features/tasks/components/TaskDeleteForm";

export function TasksPage() {
    const { data: tasks = [] } = useQuery({
        queryKey: ["tasks"],
        queryFn: getTasks,
    });

    return (
        <div className="tasksPage">
            <div className="left">
                <h2>Tasks</h2>
                <TaskList tasks={tasks} />
            </div>

            <div className="right">
                <h2>Task Management</h2>

                <section className="card">
                    <h3>Create</h3>
                    <TaskCreateForm />
                </section>

                <section className="card">
                    <h3>Delete</h3>
                    <TaskDeleteForm />
                </section>

                <section className="card">
                    <h3>Update</h3>
                    <form>
                        <input placeholder="Task ID" />
                        <br></br>
                        <input placeholder="New Name" />
                        <button type="submit">Update</button>
                    </form>
                </section>
            </div>
        </div>
    );
}