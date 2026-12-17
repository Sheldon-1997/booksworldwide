import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/distribution");
export default function Page() { return <><PageSchema path="/distribution" /><StorePage kind="distribution" /></>; }
