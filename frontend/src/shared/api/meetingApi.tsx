import type { Meeting } from "../types/meeting";
import { api } from "./api";

export type MeetingCreate = {
    title: string;
    start_time: string;   // ISO datetime
    end_time: string;     // ISO datetime
    category_id: number;
    ignore_for_planning?: boolean;
};

export type MeetingEdit = {
    id: string;
    title?: string;
    start_time?: string;   // ISO datetime
    end_time?: string;     // ISO datetime
    category_id?: number;
    ignore_for_planning?: boolean;
}

export async function createMeeting(meeting: MeetingCreate) {
    await api.post("/meetings", meeting);
}

export async function deleteMeeting(id: string) {
    await api.delete(`/meetings/${id}`);
}

export async function getMeeting(id: string): Promise<Meeting> {
    const response = await api.get(`/meetings/${id}`);
    return response.data;
}

export async function getMeetings(): Promise<Meeting[]> {
    const response = await api.get("/meetings");
    return response.data;
}

export async function editMeeting(meeting: MeetingEdit) {
    const { id, ...data } = meeting;

    console.log("sending:");
    console.dir(data);
    console.log("at endpoint:");
    console.log(`/meetings/${id}`);

    const response = await api.patch(`/meetings/${id}`, data, {
        headers: {
            "Content-Type": "application/json"
        }
    });
    return response.data;
}
