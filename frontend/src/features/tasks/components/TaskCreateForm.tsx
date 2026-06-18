import { useMutation } from "@tanstack/react-query";
import { useState, type FormEvent } from "react";
import { createTask } from "../../../shared/api/taskApi";
import { Button } from "../../../components/ui/Button";
import { NumberInput } from "../../../components/ui/NumberInput";
import { DateInput } from "../../../components/ui/DateInput";
import { TextInput } from "../../../components/ui/TextInput";
import { queryClient } from "../../../shared/queryClient";


export function TaskCreateForm() {
    const createTaskMutation = useMutation({
        mutationFn: createTask,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["tasks"] });
        },
    });

    const [title, setTitle] = useState("");
    const [description, setDescription] = useState("");
    const [deadline, setDeadline] = useState<string | undefined>(undefined);
    const [estimatedProgress, setEstimatedProgress] = useState<number>(0);
    const [cognitaveLoad, setCognitaveLoad] = useState<number>(0);
    const [estimatedTime, setEstimatedTime] = useState<number | undefined>(0);

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
        e.preventDefault();

        await createTaskMutation.mutateAsync({
            title,
            description,
            deadline,
            estimated_progress: estimatedProgress ? estimatedProgress : 0,
            cognitave_load: cognitaveLoad ? cognitaveLoad : 0,
            estimated_time: estimatedTime ? estimatedTime : undefined,
            category_id: 1,
        });

        queryClient.invalidateQueries({ queryKey: ["tasks"] });

        setTitle("");
        setDescription("");
        setDeadline(undefined);
        setEstimatedProgress(0);
        setCognitaveLoad(0);
        setEstimatedTime(undefined);
    }

    return (
        <form onSubmit={handleSubmit}>
            <TextInput label="Task Name*" value={title} onChange={setTitle} size="small" />
            <TextInput label="Description" value={description} onChange={setDescription} size="medium" />
            <DateInput label="Deadline" value={deadline} onChange={setDeadline} size="large" />
            <NumberInput label="Estimated Progress" value={estimatedProgress} onChange={setEstimatedProgress} size="medium" />
            <NumberInput label="Cognitave Load" value={cognitaveLoad} onChange={setCognitaveLoad} size="medium" />
            <NumberInput label="Estimated Time" value={estimatedTime} onChange={setEstimatedTime} size="medium" />
            <Button type="submit">
                Create
            </Button>
        </form>
    );
}