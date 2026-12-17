import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { StorePage } from "../StorePage";
export const metadata = pageMetadata("/childrens");
export default function Page() { return <><PageSchema path="/childrens" /><StorePage kind="childrens" /></>; }
