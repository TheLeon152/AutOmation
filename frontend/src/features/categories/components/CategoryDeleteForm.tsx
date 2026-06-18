import { useMutation } from "@tanstack/react-query";
import { useState, type FormEvent } from "react";
import { TextInput } from "../../../components/ui/TextInput";
import { Button } from "../../../components/ui/Button";
import { deleteCategory } from "../../../shared/api/categoryApi";
import { queryClient } from "../../../shared/queryClient";

export function CategoryDeleteForm() {
    const [id, setId] = useState("");

    const deleteCategoryMutation = useMutation({
        mutationFn: deleteCategory,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["categories"] });
            setId("");
        },
        onError: (error) => {
            console.log("DELETE FAILED", error);
        }
    });

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
        e.preventDefault();

        await deleteCategoryMutation.mutateAsync(id);
        queryClient.invalidateQueries({ queryKey: ["categories"] });
    }

    return (
        <form onSubmit={handleSubmit}>
            <h3>Delete Category</h3>
            <TextInput label="Category-id*" value={id} onChange={setId} size="small" />
            <Button type="submit">
                Delete
            </Button>
        </form>
    );
}