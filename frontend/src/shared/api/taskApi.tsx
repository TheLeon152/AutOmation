import type { Task } from "../types/task";
import { api } from "./api";

export type TaskCreate = {
    title: string;
    description?: string;
    deadline?: string; // ISO String!
    estimated_progress?: number;
    cognitave_load?: number;
    estimated_time?: number;
    category_id: number;
};

export async function createTask(data: TaskCreate) {
    await api.post("/tasks", data);
}

export async function getTasks(): Promise<Task[]> {
    const response = await api.get("/tasks");
    return response.data;
}

export async function deleteTask(id: string) {
    await api.delete(`/tasks/${id}`);
}