import type { ReactNode } from "react";

export interface Column<T> {
    header: string;
    render: (row: T) => ReactNode;
    className?: string;
}

interface DataTableProps<T> {
    data: T[];
    columns: Column<T>[];
    emptyMessage?: string;
}

export const DataTable = <T,>({ data, columns, emptyMessage = "No records found." }: DataTableProps<T>) => {
    if (data.length === 0) {
        return <p className="table__empty">{emptyMessage}</p>;
    }

    return (
        <div className="table__container">
            <table className="table">
                <thead className="table__head">
                    <tr>
                        {columns.map((column) => (
                            <th key={column.header} scope="col" className={`table__header ${column.className ?? ""}`}>
                                {column.header}
                            </th>
                        ))}
                    </tr>
                </thead>
                <tbody className="table__body">
                    {data.map((row, index) => (
                        <tr key={index} className="table__row">
                            {columns.map((column) => (
                                <td key={column.header} className={`table__cell ${column.className ?? ""}`}>
                                    {column.render(row)}
                                </td>
                            ))}
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
};
