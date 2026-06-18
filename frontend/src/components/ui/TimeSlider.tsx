import { useState } from "react";
import "./ui.css";

type TimeSliderProps = {
  minTime?: string;
  maxTime?: string;
  step?: number;
  onChange?: (time: string) => void;
};

export function TimeSlider({
  minTime = "06:30",
  maxTime = "20:00",
  step = 15,
  onChange,
}: TimeSliderProps) {
  const timeToMinutes = (time: string): number => {
    const [h, m] = time.split(":").map(Number);
    return h * 60 + m;
  };

  const minutesToTime = (minutes: number): string => {
    const h = Math.floor(minutes / 60);
    const m = minutes % 60;

    return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}`;
  };

  const min = timeToMinutes(minTime);
  const max = timeToMinutes(maxTime);

  const [value, setValue] = useState<number>(min);

  const progress = ((value - min) / (max - min)) * 100;

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const minutes = Number(e.target.value);
    setValue(minutes);
    onChange?.(minutesToTime(minutes));
  };

  return (
    <div className="time-slider-container">
      <div className="time-slider-header">
        <span className="time-slider-label">Time</span>
        <span className="time-slider-value">{minutesToTime(value)}</span>
      </div>

      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={handleChange}
        className="time-slider"
        style={
          {
            "--progress": `${progress}%`,
          } as React.CSSProperties
        }
      />

      <div className="time-slider-footer">
        <span>{minTime}</span>
        <span>{maxTime}</span>
      </div>
    </div>
  );
}