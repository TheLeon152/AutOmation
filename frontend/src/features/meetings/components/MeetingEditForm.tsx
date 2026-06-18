import { useMutation } from "@tanstack/react-query";
import { useState, type FormEvent } from "react";
import { queryClient } from "../../../shared/queryClient";
import { editMeeting } from "../../../shared/api/meetingApi";
import { TextInput } from "../../../components/ui/TextInput";
import { DateInput } from "../../../components/ui/DateInput";
import { Checkbox } from "../../../components/ui/Checkbox";
import { Button } from "../../../components/ui/Button";

export function MeetingEditForm() {
    const [meetingId, setMeetingId] = useState("");
    const [title, setTitle] = useState("");
    const [starttime, setStarttime] = useState("");
    const [endtime, setEndtime] = useState("");
    const [categoryId, setCategoryId] = useState("");
    const [ignoreForPlaning, setIgnoreForPlaning] = useState(true);

    const editMeetingMutation = useMutation({
        mutationFn: editMeeting,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["meetings"] });
            setMeetingId("");
            setTitle("");
            setStarttime("");
            setEndtime("");
            setCategoryId("");
        },
        onError: (error) => {
            console.log("DELETE FAILED", error);
        }
    });

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
        e.preventDefault();

        const payload = {
            id: meetingId,
            ...(title.trim() !== "" ? { title } : {}),
            ...(starttime ? { start_time: starttime } : {}),
            ...(endtime ? { end_time: endtime } : {}),
            ...(categoryId ? { category_id: Number(categoryId) } : {}),
            ignore_for_planning: ignoreForPlaning,
        };

        await editMeetingMutation.mutateAsync(payload);
        queryClient.invalidateQueries({ queryKey: ["meetings"] });
    }

    return (
        <form onSubmit={handleSubmit}>
            <h3>Create Meeting</h3>
            <TextInput label="Meeting-ID" value={meetingId} onChange={setMeetingId} size="small"  />
            <TextInput label="Title" value={title} onChange={setTitle} size="small"  />
            <DateInput label="Starttime" value={starttime} onChange={setStarttime} size="small"  />
            <DateInput label="Endtime" value={endtime} onChange={setEndtime} size="small"  />
            <TextInput label="Category-ID" value={categoryId} onChange={setCategoryId} size="small"  />
            <Checkbox
                label="Ignore for planning"
                checked={ignoreForPlaning}
                onChange={setIgnoreForPlaning}
            />
            <br></br>
            <Button type="submit">
                Edit
            </Button>
        </form>
    );
}