import { useState, type FormEvent } from "react";
import { TextInput } from "../../../components/ui/TextInput";
import { Button } from "../../../components/ui/Button";
import { useMutation } from "@tanstack/react-query";
import { createCategory } from "../../../shared/api/categoryApi";
import { queryClient } from "../../../shared/queryClient";


export function CategoryAddForm() {
    const [name, setName] = useState("");

    const createCategoryMutation = useMutation({
        mutationFn: createCategory,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["categories"] });
        },
    });

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
            e.preventDefault();
            await createCategoryMutation.mutateAsync(name);
            queryClient.invalidateQueries({ queryKey: ["categories"] });
            setName("");
        }

    return (
        <form onSubmit={handleSubmit}>
            <h3>Add Category</h3>
            <TextInput label="Categoryname*" value={name} onChange={setName} size="small" />
            <Button type="submit">
                Add
            </Button>
        </form>
    );
}
