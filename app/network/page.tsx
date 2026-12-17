import { pageMetadata } from "../../lib/seo";
import { PageSchema } from "../PageSchema";
import { NetworkPage } from "../NetworkPage";

export const metadata = pageMetadata("/network");

export default function DistributionNetworkPage() {
  return <><PageSchema path="/network" /><NetworkPage /></>;
}
