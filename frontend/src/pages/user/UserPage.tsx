import { useQuery } from "@tanstack/react-query";
import { getCategories } from "../../shared/api/categoryApi";
import { CategoryList } from "../../features/categories/components/CategoryList";
import { UserHeader } from "../../features/user/components/UserHeader";
import { CategoryAddForm } from "../../features/categories/components/CategoryAddForm";
import { CategoryDeleteForm } from "../../features/categories/components/CategoryDeleteForm";
import { ContextSwitchForm } from "../../features/categories/components/ContextSwitchForm";

export function UserPage() {
    const { data: categories = [] } = useQuery({
        queryKey: ["categories"],
        queryFn: getCategories,
    });

    return (
        <div className="userPage">

            {/* Top Bar */}
            <div className="userHeader">
                <UserHeader></UserHeader>
            </div>

            {/* Main Area */}
            <div className="userContent">

                {/* Left side */}
                <div className="userLeft">
                    <h2>Categories</h2>

                    <div className="panel">
                        <CategoryList categories={categories}></CategoryList>
                    </div>
                </div>

                {/* Right side */}
                <div className="userRight">
                    <h2>Category Management</h2>

                    <div className="panel">
                        <CategoryAddForm></CategoryAddForm>
                    </div>

                    <div className="panel">
                        <CategoryDeleteForm></CategoryDeleteForm>
                    </div>

                    <div className="panel">
                        <ContextSwitchForm></ContextSwitchForm>
                    </div>
                </div>

            </div>
        </div>
    );
}