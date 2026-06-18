import { useState, type FormEvent } from "react";
import { TextInput } from "../../../components/ui/TextInput";
import { useMutation } from "@tanstack/react-query";
import { deleteTask } from "../../../shared/api/taskApi";
import { Button } from "../../../components/ui/Button";
import { queryClient } from "../../../shared/queryClient";

export function TaskDeleteForm() {
    const [id, setId] = useState("");

    const deleteTaskMutation = useMutation({
        mutationFn: deleteTask,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["tasks"] });
        },
    });

    function handleSubmit(e: FormEvent<HTMLFormElement>): void {
        e.preventDefault();

        deleteTaskMutation.mutate(id);
        setId("");
    }

    return (
        <form onSubmit={handleSubmit}>
            <TextInput label="Task ID" value={id} onChange={setId} size="small"  />
            <Button type="submit">
                Delete
            </Button>
        </form>
    );
}