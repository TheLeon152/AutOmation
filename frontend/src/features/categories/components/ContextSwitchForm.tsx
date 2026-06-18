import { useState, type FormEvent } from "react";
import { queryClient } from "../../../shared/queryClient";
import { useMutation } from "@tanstack/react-query";
import { setContextSwitch } from "../../../shared/api/categoryApi";
import type { Edge } from "../../../shared/types/edge";
import { TextInput } from "../../../components/ui/TextInput";
import { NumberInput } from "../../../components/ui/NumberInput";
import { Button } from "../../../components/ui/Button";

export function ContextSwitchForm() {
    const [from_id, setFrom_id] = useState("");
    const [to_id, setTo_id] = useState("");
    const [weight, setWeight] = useState(0);

    const createContextSwitchMutation = useMutation({
        mutationFn: setContextSwitch,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["edges"] });
        },
    });

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
        e.preventDefault();

        const edge: Edge = { from_id, to_id, value: weight };
        await createContextSwitchMutation.mutateAsync(edge);
        queryClient.invalidateQueries({ queryKey: ["edges"] });
    }

    return (
        <form onSubmit={handleSubmit}>
            <h3>Edge / Dependency</h3>
            <TextInput label="from Category (ID)*" value={from_id} onChange={setFrom_id} size="small" />
            <TextInput label="to Category (ID)*" value={to_id} onChange={setTo_id} size="small" />
            <NumberInput label="Context Switch Load*" value={weight} onChange={setWeight} size="medium" />
            <Button type="submit">
                Create Edge
            </Button>
        </form>
    );
}