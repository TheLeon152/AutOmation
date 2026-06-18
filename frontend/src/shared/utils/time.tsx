
export function minutesToTime(minutes: number): string {
    const h = Math.floor(minutes / 60);
    const m = minutes % 60;
    return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}`;
};

export function timeToMinutes(time: string): number {
    const [h, m] = time.split(":").map(Number);
    return h * 60 + m;
};

export function parseTime(value: string): number | null {
    const match = value.match(/^(\d{1,2}):(\d{2})$/);
    if (!match) return null;

    const h = Number(match[1]);
    const m = Number(match[2]);

    if (h < 0 || h > 23 || m < 0 || m > 59) return null;

    return h * 60 + m;
};

export function snap(value: number, step: number): number {
    return Math.round(value / step) * step;
}

export function clamp(value: number, minVal: number, maxVal: number): number {
    return Math.min(Math.max(value, minVal), maxVal);
}