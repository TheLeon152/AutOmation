export type Meeting = {
    title: string;
    start_time: string;   // ISO datetime
    end_time: string;     // ISO datetime
    category_id: number;
    ignore_for_planing?: boolean;
};