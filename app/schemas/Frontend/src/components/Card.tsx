import type { ReactNode } from "react";

interface CardProps {
    title?: string;
    children: ReactNode;
    footer?: ReactNode;
}

export const Card = ({ title, children, footer }: CardProps) => (
    <section className="card">
        {title ? <header className="card__header">{title}</header> : null}
        <div className="card__body">{children}</div>
        {footer ? <footer className="card__footer">{footer}</footer> : null}
    </section>
);
