import type { Category } from "../types/category";
import type { Edge } from "../types/edge";
import { api } from "./api";

export async function createCategory(name: string) {
    await api.post("/categories", { name: name });
}

export async function deleteCategory(id: string) {
    await api.delete(`/categories/${id}`);
}

export async function getCategories(): Promise<Category[]> {
    const response = await api.get("/categories");
    return response.data;
}

export async function setContextSwitch(edge: Edge) {
    await api.post("/categories/context-switch", edge);
}
