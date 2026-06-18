import "./ui.css";

type Props = {
    label: string;
    value: string | undefined;
    onChange: (newValue: string) => void;
    size?: "small" | "medium" | "large";
};

export function DateInput({ label, value, onChange, size }: Props) {
    return (
        <div className="ui-field">
            <label className="ui-lable">{label}</label>
            <input
                type="datetime-local"
                className={`ui-input${size ? `-${size}` : ''}`}
                value={value}
                onChange={(e) => onChange(e.target.value)}
            />
        </div>
    );
}