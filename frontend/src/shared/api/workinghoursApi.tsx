import type { Workinghours } from "../types/workinghours";
import { api } from "./api";


export async function updateWorkinghours(data: Workinghours) {
    await api.put("/working-hours/week", data);
}

export async function getWorkinghours(): Promise<Workinghours> {
    const res = await api.get("/working-hours/week");
    return res.data;
}
