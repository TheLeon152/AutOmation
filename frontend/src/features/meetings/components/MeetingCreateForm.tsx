import { useState, type FormEvent } from "react";
import { Button } from "../../../components/ui/Button";
import { DateInput } from "../../../components/ui/DateInput";
import { TextInput } from "../../../components/ui/TextInput";
import { useMutation } from "@tanstack/react-query";
import { queryClient } from "../../../shared/queryClient";
import { createMeeting } from "../../../shared/api/meetingApi";
import { Checkbox } from "../../../components/ui/Checkbox";

export function MeetingCreateForm() {
    const [title, setTitle] = useState("");
    const [starttime, setStarttime] = useState("");
    const [endtime, setEndtime] = useState("");
    const [categoryId, setCategoryId] = useState("");
    const [ignoreForPlaning, setIgnoreForPlaning] = useState(true);

    const createMeetingMutation = useMutation({
        mutationFn: createMeeting,
        onSuccess: () => {
            queryClient.invalidateQueries({ queryKey: ["meetings"] });
            setTitle("");
            setStarttime("");
            setEndtime("");
        },
        onError: (error) => {
            console.log("DELETE FAILED", error);
        }
    });

    async function handleSubmit(e: FormEvent<HTMLFormElement>) {
        e.preventDefault();

        await createMeetingMutation.mutateAsync({
            title: title,
            start_time: starttime,
            end_time: endtime,
            category_id: categoryId,
            ignore_for_planning: ignoreForPlaning
        });
        queryClient.invalidateQueries({ queryKey: ["meetings"] });
    }

    return (
        <form onSubmit={handleSubmit}>
            <h3>Create Meeting</h3>
            <TextInput label="Title" value={title} onChange={setTitle} size="small"  />
            <DateInput label="Starttime" value={starttime} onChange={setStarttime} size="small"  />
            <DateInput label="Endtime" value={endtime} onChange={setEndtime} size="small"  />
            <TextInput label="Category ID" value={categoryId} onChange={setCategoryId} size="small"  />
            <Checkbox
                label="Ignore for planning"
                checked={ignoreForPlaning}
                onChange={setIgnoreForPlaning}
            />
            <br></br>
            <Button type="submit">
                Create
            </Button>
        </form>
    );
}