import type { Category } from "../../../shared/types/category";

type Props = {
    category: Category,
};

export function CategoryItem({ category }: Props) {
    return (
        <li className="categoryItem">
            <div className="categoryTitle">{ category.name } ({ category.id })</div>
        </li>
    );
}