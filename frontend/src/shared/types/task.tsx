 export type Task = {
    id: number;
    title: string;
    description?: string;
    deadline?: string; // ISO String!
    estimated_progress?: number;
    cognitave_load?: number;
    estimated_time?: number;
    category_id: number;
};