export const ErrorMessage = ({ message }: { message: string | null }) =>
    message ? <div className="error-message">{message}</div> : null;
