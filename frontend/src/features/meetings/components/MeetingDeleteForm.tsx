import { useState, type FormEvent } from "react";
import { TextInput } from "../../../components/ui/TextInput";
import { Button } from "../../../components/ui/Button";
import { useMutation } from "@tanstack/react-query";
import { queryClient } from "../../../shared/queryClient";
import { deleteMeeting } from "../../../shared/api/meetingApi";

export function MeetingDeleteForm() {
    const [id, setId] = useState("");

    const createMeetingMutation = useMutation({
        mutationFn: deleteMeeting,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["meetings"] });
            setId("");
        },
        onError: (error) => {
            console.log("DELETE FAILED", error);
        }
    });

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
        e.preventDefault();

        await createMeetingMutation.mutateAsync(id);
        queryClient.invalidateQueries({ queryKey: ["meetings"] });
    }

    return (
        <form onSubmit={handleSubmit}>
            <h3>Delete Meeting</h3>
            <TextInput label="Meeting-ID" value={id} onChange={setId} size="small" />
            <Button type="submit">
                Delete
            </Button>
        </form>
    );
}