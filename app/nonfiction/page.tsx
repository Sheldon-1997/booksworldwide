import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/nonfiction");
export default function Page() { return <><PageSchema path="/nonfiction" /><StorePage kind="nonfiction" /></>; }
