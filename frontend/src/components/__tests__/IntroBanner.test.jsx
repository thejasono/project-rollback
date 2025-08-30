import { render, screen } from "@testing-library/react";
import { BrowserRouter } from "react-router-dom";
import IntroBanner from "../IntroBanner.jsx";

describe("IntroBanner", () => {
  it("shows a link to the quiz", () => {
    render(
      <BrowserRouter>
        <IntroBanner />
      </BrowserRouter>
    );
    const link = screen.getByRole("link", { name: /take the quiz/i });
    expect(link).toHaveAttribute("href", "/quiz");
  });
});
