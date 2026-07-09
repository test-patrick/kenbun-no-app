import { z } from "zod";

export const Greeting = z.object({ message: z.string() });
