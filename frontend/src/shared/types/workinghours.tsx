export type WorkinghoursDay = {
  start_time: string; // "07:00"
  end_time: string;   // "15:45"
};

export type Workinghours = {
  week: Record<number, WorkinghoursDay>;
};

export const DAYS: { label: string; key: number }[] = [
  { label: "Montag", key: 0 },
  { label: "Dienstag", key: 1 },
  { label: "Mittwoch", key: 2 },
  { label: "Donnerstag", key: 3 },
  { label: "Freitag", key: 4 },
];