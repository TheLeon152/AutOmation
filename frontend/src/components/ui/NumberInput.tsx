import "./ui.css";

type Props = {
    label: string;
    value: number | undefined;
    onChange: (newValue: number) => void;
    min?: number;
    max?: number;
    step?: number;
    size?: "small" | "medium" | "large";
};

export function NumberInput({ label, value, onChange, min, max, step, size }: Props) {
    return (
        <div className="ui-field">
            <label className="ui-lable">{label}</label>
            <input
                type="number"
                className={`ui-input${size ? `-${size}` : ''}`}
                value={value}
                onChange={(e) => onChange(parseFloat(e.target.value))}
                min={min}
                max={max}
                step={step}
            />
        </div>
    );
}