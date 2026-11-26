type RevisionSaved = Readonly<{ kind: "saved"; revision: number; title: string }>;
type RevisionRemoved = Readonly<{ kind: "removed"; revision: number }>;
export type IndexEvent = RevisionSaved | RevisionRemoved;

export function parseIndexEvent(value: unknown): IndexEvent {
    if (typeof value !== "object" || value === null || Array.isArray(value)
        || !("kind" in value) || !("revision" in value)) {
        throw new TypeError("Expected an index event object");
    }
    const { kind, revision } = value;
    if (typeof revision !== "number" || !Number.isSafeInteger(revision) || revision < 1) {
        throw new TypeError("Expected a positive integer revision");
    }
    if (kind === "saved" && "title" in value && typeof value.title === "string") {
        return { kind, revision, title: value.title };
    }
    if (kind === "removed") {
        return { kind, revision };
    }
    throw new TypeError("Invalid index event payload");
}

export function projection(event: IndexEvent): Readonly<{ revision: number; title: string | null }> {
    switch (event.kind) {
        case "saved":
            return { revision: event.revision, title: event.title };
        case "removed":
            return { revision: event.revision, title: null };
        default: {
            const unexpected: never = event;
            throw new Error(`Unhandled event: ${unexpected}`);
        }
    }
}
