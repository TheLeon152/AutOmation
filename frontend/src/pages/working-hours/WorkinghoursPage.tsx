import { useState } from "react";
import { RangeTimeSlider } from "../../components/ui/RangeTimeSlider";
import { Button } from "../../components/ui/Button";
import { updateWorkinghours } from "../../shared/api/workinghoursApi";
import { DAYS, type Workinghours } from "../../shared/types/workinghours";

export function WorkingHoursPage() {
    const [workingHours, setWorkingHours] = useState<Workinghours>({
        week: {
            0: { start_time: "07:00", end_time: "15:45" },
            1: { start_time: "07:00", end_time: "15:45" },
            2: { start_time: "07:00", end_time: "15:45" },
            3: { start_time: "07:00", end_time: "15:45" },
            4: { start_time: "07:00", end_time: "15:45" },
        }
    });

    const updateDay = (
        day: number,
        start: string,
        end: string
    ) => {
        setWorkingHours((prev) => ({
            week: {
            ...prev.week,
            [day]: { start_time: start, end_time: end },
            },
        }));
    };

    return (
        <div>
            <h1>Working Hours Page</h1>
            {DAYS.map((d) => (
                <RangeTimeSlider
                    key={d.key}
                    name={d.label}
                    onChange={(start, end) => updateDay(d.key, start, end)}
                />
            ))}
            <Button onClick={() => updateWorkinghours(workingHours)}>Aktualisieren</Button>
        </div>
    );
}