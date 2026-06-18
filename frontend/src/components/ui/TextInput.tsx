import "./ui.css";

type Props = {
    label: string;
    value: string;
    onChange: (newValue: string) => void;
    placeholder?: string;
    size?: "small" | "medium" | "large";
};

export function TextInput({ label, value, onChange, placeholder, size }: Props) {
    return (
        <div className="ui-field">
            <label className="ui-lable">{label}</label>
            <input
                type="text"
                className={`ui-input${size ? `-${size}` : ''}`}
                value={value}
                onChange={(e) => onChange(e.target.value)}
                placeholder={placeholder}
            />
        </div>
    );
}