import React from "react";
import styles from "./Checkbox.module.css";

type CheckboxProps = {
  label?: string;
  checked: boolean;
  onChange: (checked: boolean) => void;
  disabled?: boolean;
  id?: string;
};

export const Checkbox: React.FC<CheckboxProps> = ({
  label,
  checked,
  onChange,
  disabled = false,
  id,
}) => {
  return (
    <label
      className={`${styles.checkboxWrapper} ${
        disabled ? styles.disabled : ""
      }`}
    >
      <input
        id={id}
        type="checkbox"
        checked={checked}
        disabled={disabled}
        onChange={(e) => onChange(e.target.checked)}
        className={styles.input}
      />

      <span className={styles.customBox} aria-hidden="true" />

      {label && <span className={styles.label}>{label}</span>}
    </label>
  );
};