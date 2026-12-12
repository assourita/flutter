import { useOutletContext } from "react-router-dom";

type ChromeContext = {
  openMobileNav?: () => void;
};

export function usePageChrome() {
  return useOutletContext<ChromeContext>();
}
