import { useEffect, useState } from "react";
import "./ui.css";
import { clamp, minutesToTime, parseTime, snap, timeToMinutes } from "../../shared/utils/time";

type RangeTimeSliderProps = {
  minTime?: string;
  maxTime?: string;
  step?: number;
  onChange?: (start: string, end: string) => void;
  name?: string;
};

const THUMB_SIZE = 22;
const THUMB_RADIUS = THUMB_SIZE / 2;

export function RangeTimeSlider({
  minTime = "06:30",
  maxTime = "20:00",
  step = 15,
  onChange,
  name
}: RangeTimeSliderProps) {
    const min = timeToMinutes(minTime);
    const max = timeToMinutes(maxTime);

    const emit = (s: number, e: number) => {
        onChange?.(minutesToTime(s), minutesToTime(e));
    };

    const [start, setStart] = useState(min);
    const [end, setEnd] = useState(min + 60);

    const [startDraft, setStartDraft] = useState(minutesToTime(start));
    const [endDraft, setEndDraft] = useState(minutesToTime(end));

    useEffect(() => {
        setStartDraft(minutesToTime(start));
    }, [start]);

    useEffect(() => {
        setEndDraft(minutesToTime(end));
    }, [end]);

    const commitStart = () => {
        const parsed = parseTime(startDraft);
        if (parsed === null) {
            setStartDraft(minutesToTime(start));
            return;
        }

        const snapped = snap(parsed, step);
        const newStart = clamp(snapped, min, end - step);

        setStart(newStart);
        emit(newStart, end);
    };

    const commitEnd = () => {
        const parsed = parseTime(endDraft);
        if (parsed === null) {
            setEndDraft(minutesToTime(end));
            return;
        }

        const snapped = snap(parsed, step);
        const newEnd = clamp(snapped, start + step, max);

        setEnd(newEnd);
        emit(start, newEnd);
    };

    const updateStart = (value: number) => {
        const newStart = clamp(value, min, end - step);
        setStart(newStart);
        emit(newStart, end);
    };

    const updateEnd = (value: number) => {
        const newEnd = clamp(value, start + step, max);
        setEnd(newEnd);
        emit(start, newEnd);
    };

    const range = max - min;
    const startPct = ((start - min + THUMB_RADIUS) / (range + THUMB_SIZE)) * 100;
    const endPct = ((end - min + THUMB_RADIUS) / (range + THUMB_SIZE)) * 100;


    return (
        <div className="range-container">
            <div className="range-header">
                {name && <span className="range-name">{name}</span>}
                <span className="range-value">
                    <input
                        className="time-input"
                        value={startDraft}
                        onChange={(e) => setStartDraft(e.target.value)}
                        onBlur={commitStart}
                        onKeyDown={(e) => {
                                if (e.key === "Enter") {
                                    commitStart();
                                    (e.target as HTMLInputElement).blur();
                                }
                            }
                        }
                    />
                    <span> - </span>
                    <input
                        className="time-input"
                        value={endDraft}
                        onChange={(e) => setEndDraft(e.target.value)}
                        onBlur={commitEnd}
                        onKeyDown={(e) => {
                                if (e.key === "Enter") {
                                    commitEnd();
                                    (e.target as HTMLInputElement).blur();
                                }
                            }
                        }
                    />
                </span>
            </div>

            <div className="range-slider-wrapper">
                <div
                    className="range-highlight"
                    style={{
                        left: `${startPct}%`,
                        width: `${endPct - startPct}%`,
                    }}
                />

                <input
                    type="range"
                    min={min}
                    max={max}
                    step={step}
                    value={start}
                    onChange={(e) => updateStart(Number(e.target.value))}
                    className="range-slider start"
                />

                <input
                    type="range"
                    min={min}
                    max={max}
                    step={step}
                    value={end}
                    onChange={(e) => updateEnd(Number(e.target.value))}
                    className="range-slider end"
                />
            </div>

            <div className="range-footer">
                <span>{minTime}</span>
                <span>{maxTime}</span>
            </div>
        </div>
    );
}