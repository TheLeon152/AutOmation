import type { Category } from "../../../shared/types/category"
import { CategoryItem } from "./CategoryItem";

type Props = {
    categories: Category[]
};

export function CategoryList({ categories }: Props) {
    return (
        <ul className="categoryList">
          {categories.map((category) => (
            <CategoryItem key={category.id} category={category} />
          ))}
        </ul>
      );
}