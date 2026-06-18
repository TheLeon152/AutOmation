import "./ui.css";

type Props = {
    children: React.ReactNode;
    onClick?: () => void;
    variant?: "primary" | "secondary";
    type?: "button" | "submit" | "reset";
};

export function Button({ children, onClick, variant = "primary", type = "button" }: Props) {
    return (
        <button className={`ui-button ${variant}`} onClick={onClick} type={type}>
            {children}
        </button>
    );
}