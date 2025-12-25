import type { ReactNode } from "react";

interface FormFieldProps {
    label: string;
    htmlFor: string;
    children: ReactNode;
    hint?: string;
}

export const FormField = ({ label, htmlFor, children, hint }: FormFieldProps) => (
    <label htmlFor={htmlFor} className="form-field">
        <span className="form-field__label">{label}</span>
        {children}
        {hint ? <span className="form-field__hint">{hint}</span> : null}
    </label>
);
