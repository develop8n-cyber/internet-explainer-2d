"""
How the Internet Works - 2D Animated Explainer
Render engine: Manim Community Edition

Render locally:
    manim -qh internet_explainer.py InternetExplainer

Render on GitHub Actions:
    Push to main or run workflow_dispatch.
    Output: media/videos/internet_explainer/1080p60/InternetExplainer.mp4
"""

from manim import *


def make_device(scale=0.7, color=BLUE):
    device = VGroup()
    screen = RoundedRectangle(
        width=1.8 * scale, height=1.2 * scale,
        corner_radius=0.1 * scale,
        stroke_color=color, stroke_width=3, fill_color=BLACK, fill_opacity=0.9
    )
    base = RoundedRectangle(
        width=1.9 * scale, height=0.5 * scale,
        corner_radius=0.08 * scale,
        stroke_color=GREY, stroke_width=2, fill_color=DARK_GREY, fill_opacity=0.8
    )
    base.next_to(screen, DOWN, buff=0.05 * scale, aligned_edge=LEFT)
    device.add(screen, base)
    return device


def make_router(scale=0.7, color=ORANGE):
    router = VGroup()
    body = RoundedRectangle(
        width=1.4 * scale, height=1.0 * scale,
        corner_radius=0.2 * scale,
        stroke_color=color, stroke_width=3, fill_color=color, fill_opacity=0.2
    )
    ant1 = Line(body.get_top() + LEFT * 0.3 * scale,
                body.get_top() + LEFT * 0.3 * scale + UP * 0.6 * scale,
                stroke_color=color, stroke_width=4)
    ant2 = Line(body.get_top() + RIGHT * 0.3 * scale,
                body.get_top() + RIGHT * 0.3 * scale + UP * 0.6 * scale,
                stroke_color=color, stroke_width=4)
    router.add(body, ant1, ant2)
    return router


def make_server(scale=0.7, color=GREEN):
    server = VGroup()
    rack = RoundedRectangle(
        width=1.6 * scale, height=2.2 * scale,
        corner_radius=0.15 * scale,
        stroke_color=color, stroke_width=3, fill_color=DARK_GREY, fill_opacity=0.9
    )
    for i in range(4):
        slot = Rectangle(
            width=1.4 * scale, height=0.4 * scale,
            stroke_color=color, stroke_width=1, fill_color=color, fill_opacity=0.15
        )
        slot.move_to(rack.get_center() + UP * (0.7 - i * 0.55) * scale)
        server.add(slot)
    server.add(rack)
    return server


def make_packet(color=YELLOW, scale=0.5):
    packet = VGroup()
    box = Square(side_length=0.3 * scale,
                 stroke_color=color, stroke_width=2, fill_color=color, fill_opacity=0.8)
    label = Text("data", font_size=14 * scale, color=WHITE)
    label.move_to(box.get_center())
    packet.add(box, label)
    return packet


class TitleScene(Scene):
    def construct(self):
        title = Text("How the Internet Works", font_size=48, gradient=(BLUE, TEAL))
        subtitle = Text("A 2D animated explainer", font_size=28, color=GREY)
        subtitle.next_to(title, DOWN, buff=0.5)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP), run_time=1)
        self.wait(2)
        self.play(FadeOut(title), FadeOut(subtitle))


class UserRequestsScene(Scene):
    def construct(self):
        device = make_device(scale=1.0).shift(LEFT * 3)
        label = Text("Your device\n(phone / laptop)", font_size=24)
        label.next_to(device, UP, buff=0.3)
        address_bar = Rectangle(width=2.2, height=0.5, stroke_color=WHITE,
                                fill_color=BLACK, fill_opacity=0.9)
        address_bar.move_to(device.get_top() + UP * 0.4)
        url_text = Text("www.example.com", font_size=20).move_to(address_bar.get_center())
        cursor = Text("_", font_size=20, color=YELLOW).next_to(url_text, RIGHT, buff=0.05)
        self.add(device, label, address_bar, url_text, cursor)
        self.play(Write(label), run_time=1)
        self.play(Create(address_bar), Write(url_text), run_time=1)
        for _ in range(3):
            self.play(cursor.animate.set_opacity(0), run_time=0.2)
            self.play(cursor.animate.set_opacity(1), run_time=0.2)
        click = Circle(radius=0.15, color=GREEN, fill_opacity=0.8)
        click.move_to(url_text.get_right() + RIGHT * 0.5)
        self.play(Create(click), run_time=0.4)
        self.play(FadeOut(click), run_time=0.3)
        packet = make_packet(scale=0.6)
        packet.next_to(device, RIGHT, buff=0.2)
        arrow = Arrow(device.get_right(), packet.get_left(), color=YELLOW, buff=0.1)
        self.play(Create(arrow), FadeIn(packet), run_time=0.8)
        self.play(packet.animate.shift(RIGHT * 2), run_time=1)
        self.wait(1)


class RouterAndISPScene(Scene):
    def construct(self):
        device = make_device(scale=0.8).shift(LEFT * 4)
        router = make_router(scale=0.9).shift(LEFT * 1)
        isp = RoundedRectangle(width=2.5, height=1.6, corner_radius=0.2,
                               stroke_color=RED, stroke_width=3, fill_color=RED, fill_opacity=0.15)
        isp.shift(RIGHT * 2.5)
        isp_label = Text("ISP\n(Internet Service Provider)", font_size=20).move_to(isp.get_center())
        dev_label = Text("You", font_size=20).next_to(device, UP, buff=0.2)
        r_label = Text("Home Router", font_size=20).next_to(router, DOWN, buff=0.3)
        self.add(device, router, isp, dev_label, r_label, isp_label)
        self.play(FadeIn(device), FadeIn(router), FadeIn(isp), run_time=1)
        self.play(Write(dev_label), Write(r_label), Write(isp_label), run_time=1)
        packet = make_packet(scale=0.5)
        packet.next_to(device, RIGHT, buff=0.2)
        self.play(FadeIn(packet), run_time=0.4)
        self.play(packet.animate.move_to(router.get_right() + RIGHT * 0.4), run_time=0.8)
        self.play(packet.animate.move_to(isp.get_left() + LEFT * 0.4), run_time=0.8)
        self.wait(1)


class DNSScene(Scene):
    def construct(self):
        isp = RoundedRectangle(width=2.5, height=1.6, corner_radius=0.2,
                               stroke_color=RED, stroke_width=3, fill_color=RED, fill_opacity=0.15)
        isp.shift(LEFT * 3)
        isp_label = Text("ISP", font_size=20).move_to(isp.get_center())
        dns = RoundedRectangle(width=2.5, height=1.6, corner_radius=0.2,
                               stroke_color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=0.15)
        dns.shift(RIGHT * 3)
        dns_label = Text("DNS Server\n(the phonebook)", font_size=18).move_to(dns.get_center())
        self.add(isp, dns, isp_label, dns_label)
        self.play(FadeIn(isp), FadeIn(dns), run_time=1)
        self.play(Write(isp_label), Write(dns_label), run_time=1)
        query = Text("www.example.com?", font_size=20, color=YELLOW)
        query.move_to(isp.get_right() + RIGHT * 0.6)
        self.play(FadeIn(query), run_time=0.5)
        self.play(query.animate.move_to(dns.get_left() + LEFT * 0.6), run_time=1)
        response = Text("93.184.216.34", font_size=20, color=GREEN)
        response.move_to(dns.get_left() + LEFT * 0.6)
        self.play(Transform(query, response), run_time=0.8)
        self.play(query.animate.move_to(isp.get_right() + RIGHT * 0.6), run_time=1)
        self.wait(1)


class InternetTravelScene(Scene):
    def construct(self):
        left_node = Circle(radius=0.4, color=BLUE, fill_opacity=0.2).shift(LEFT * 4)
        right_node = Circle(radius=0.4, color=BLUE, fill_opacity=0.2).shift(RIGHT * 4)
        left_label = Text("ISP", font_size=18).next_to(left_node, DOWN, buff=0.2)
        right_label = Text("Web Server", font_size=18).next_to(right_node, DOWN, buff=0.2)
        cloud = Text("The Internet\n(routers, cables, satellites)", font_size=20, color=GREY)
        cloud.move_to(ORIGIN)
        self.add(left_node, right_node, left_label, right_label, cloud)
        self.play(FadeIn(left_node), FadeIn(right_node), FadeIn(cloud), run_time=1)
        self.play(Write(left_label), Write(right_label), run_time=1)
        packets = VGroup(*[make_packet(scale=0.4) for _ in range(4)])
        packets.arrange(DOWN, buff=0.3)
        packets.move_to(left_node.get_right() + RIGHT * 0.6)
        self.play(FadeIn(packets), run_time=0.5)
        for p in packets:
            self.play(p.animate.move_to(right_node.get_left() + LEFT * 0.6), run_time=1.2)
        self.wait(1)


class ServerRespondsScene(Scene):
    def construct(self):
        server = make_server(scale=0.9).shift(RIGHT * 3)
        server_label = Text("Web Server\n(hosts the website)", font_size=18).next_to(server, UP, buff=0.3)
        user = make_device(scale=0.8).shift(LEFT * 3)
        user_label = Text("You", font_size=18).next_to(user, UP, buff=0.2)
        self.add(server, user, server_label, user_label)
        self.play(FadeIn(server), FadeIn(user), run_time=1)
        self.play(Write(server_label), Write(user_label), run_time=1)
        packet = make_packet(scale=0.5, color=GREEN)
        packet.next_to(server, LEFT, buff=0.2)
        arrow = Arrow(server.get_left(), packet.get_right(), color=GREEN, buff=0.1)
        self.play(Create(arrow), FadeIn(packet), run_time=0.6)
        self.play(packet.animate.move_to(user.get_right() + RIGHT * 0.3), run_time=1)
        self.wait(1)


class BrowserRendersScene(Scene):
    def construct(self):
        device = make_device(scale=1.0).shift(LEFT * 2)
        label = Text("Your device", font_size=20).next_to(device, UP, buff=0.2)
        browser = RoundedRectangle(width=1.5, height=0.9, corner_radius=0.08,
                                   stroke_color=WHITE, stroke_width=2, fill_color="#222222", fill_opacity=0.95)
        browser.move_to(device.get_center() + UP * 0.1)
        header = Text("Example.com", font_size=16, color=WHITE).move_to(browser.get_top() + DOWN * 0.2)
        body = Text("Welcome! This page traveled\nacross the internet to you.", font_size=12, color=GREY)
        body.move_to(browser.get_center())
        self.add(device, label, browser, header, body)
        self.play(FadeIn(device), FadeIn(browser), run_time=1)
        self.play(Write(label), Write(header), Write(body), run_time=1)
        self.wait(2)


class SummaryScene(Scene):
    def construct(self):
        steps = VGroup(
            Text("1. You type a URL (www.example.com)", font_size=24),
            Text("2. Router sends request to your ISP", font_size=24),
            Text("3. DNS turns the name into an IP address", font_size=24),
            Text("4. Packets travel across the internet", font_size=24),
            Text("5. Web server sends the page back", font_size=24),
            Text("6. Your browser shows the website", font_size=24),
        )
        steps.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        steps.move_to(ORIGIN)
        title = Text("In summary:", font_size=32, color=BLUE)
        title.next_to(steps, UP, buff=0.6)
        self.play(Write(title), run_time=1)
        for step in steps:
            self.play(FadeIn(step, shift=RIGHT * 0.5), run_time=0.6)
        self.wait(3)


class InternetExplainer(Scene):
    """Full combined video."""
    def construct(self):
        title = Text("How the Internet Works", font_size=44, gradient=(BLUE, TEAL))
        self.play(Write(title), run_time=1.5)
        self.wait(1)
        self.play(FadeOut(title), run_time=0.5)

        device = make_device(scale=0.9).shift(LEFT * 3.5)
        label = Text("You type a URL", font_size=24).next_to(device, UP, buff=0.3)
        url = Text("www.example.com", font_size=18).move_to(device.get_top() + UP * 0.5)
        self.play(FadeIn(device), Write(label), Write(url), run_time=1)

        packet = make_packet(scale=0.5)
        packet.next_to(device, RIGHT, buff=0.2)
        self.play(FadeIn(packet), run_time=0.4)

        router = make_router(scale=0.8).shift(LEFT * 0.5)
        isp = RoundedRectangle(width=2.2, height=1.4, corner_radius=0.2,
                               stroke_color=RED, stroke_width=3, fill_color=RED, fill_opacity=0.15)
        isp.shift(RIGHT * 2.5)
        isp_label = Text("ISP", font_size=18).move_to(isp.get_center())
        self.play(FadeIn(router), FadeIn(isp), Write(isp_label), run_time=1)
        self.play(packet.animate.move_to(router.get_right() + RIGHT * 0.4), run_time=0.8)
        self.play(packet.animate.move_to(isp.get_left() + LEFT * 0.4), run_time=0.8)

        dns = RoundedRectangle(width=2.2, height=1.4, corner_radius=0.2,
                               stroke_color=PURPLE, stroke_width=3, fill_color=PURPLE, fill_opacity=0.15)
        dns.shift(RIGHT * 5.5)
        dns_label = Text("DNS Server", font_size=16).move_to(dns.get_center())
        self.play(FadeIn(dns), Write(dns_label), run_time=1)
        query = Text("IP?", font_size=16, color=YELLOW).move_to(isp.get_right() + RIGHT * 0.4)
        self.play(FadeIn(query), run_time=0.4)
        self.play(query.animate.move_to(dns.get_left() + LEFT * 0.4), run_time=0.8)
        reply = Text("93.184.216.34", font_size=16, color=GREEN).move_to(dns.get_left() + LEFT * 0.4)
        self.play(Transform(query, reply), run_time=0.6)
        self.play(query.animate.move_to(isp.get_right() + RIGHT * 0.4), run_time=0.8)

        server = make_server(scale=0.8).shift(RIGHT * 8)
        s_label = Text("Web Server", font_size=16).next_to(server, UP, buff=0.2)
        self.play(FadeIn(server), Write(s_label), run_time=1)
        resp_packet = make_packet(scale=0.5, color=GREEN)
        resp_packet.next_to(server, LEFT, buff=0.2)
        self.play(FadeIn(resp_packet), run_time=0.4)
        self.play(resp_packet.animate.move_to(isp.get_right() + RIGHT * 0.4), run_time=1)
        self.play(resp_packet.animate.move_to(device.get_right() + RIGHT * 0.3), run_time=1)

        browser = RoundedRectangle(width=1.4, height=0.9, corner_radius=0.08,
                                   stroke_color=WHITE, stroke_width=2, fill_color="#222222", fill_opacity=0.95)
        browser.move_to(device.get_center() + UP * 0.1)
        page = Text("example.com loaded!", font_size=14, color=WHITE).move_to(browser.get_center())
        self.play(FadeIn(browser), Write(page), run_time=1)
        self.wait(2)

        self.play(*[FadeOut(m) for m in self.mobjects], run_time=1)
        end = Text("Thanks for watching!", font_size=36, color=TEAL)
        self.play(Write(end), run_time=1.5)
        self.wait(2)