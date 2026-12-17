import { pageMetadata } from "../lib/seo";
import { PageSchema } from "./PageSchema";
import { DistributionHome } from "./DistributionHome";

export const metadata = pageMetadata("/");

export default function Home() {
  return <><PageSchema path="/" /><DistributionHome /></>;
}
